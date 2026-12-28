# abliter8-ai/Gemma-4-12B-it-FITQ2-2.5bpw

## Resumen

Gemma-4-12B-it-FITQ2-2.5bpw es una cuantizacion extrema del modelo multimodal google/gemma-4-12B-it, publicada por abliter8-ai el 24 de diciembre de 2026. Se trata de un checkpoint padre (parent checkpoint) en formato FITQ 2.0 a 2,5 bits por peso (bpw), construido con la libreria exllamav3 y distribuido en shards safetensors de 5,25 GB (4,95 GiB en 5 ficheros grandes). El modelo soporta entradas de texto, imagen y audio con una ventana de contexto de 262.144 tokens, segun la model card.

El interes de esta variante es el compromiso entre velocidad y precision: la propia tarjeta indica que a 2,5 bpw se alcanzan velocidades altas de decodificacion (91+ tok/s en configuraciones `-BASALT` y 146,6 en GB10 C12) pero con una KLD elevada de 0,6411 frente a 0,0703 del checkpoint de 4,5 bpw. Es, por tanto, una opcion orientada a maxima compresion y throughput, no a tareas criticas en precision, y el autor recomienda explicita­mente el tier de 4,5 bpw cuando el VRAM permite unos 8,6 GiB.

El repositorio tiene 143 descargas y 0 likes en el momento de la consulta, y no consta ningun registro de ejecucion verificado en el registro del autor para esta revision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base `gemma4_unified`, segun tags); arquitectura interna no detallada en la informacion disponible |
| Parametros totales | 12.000 millones aproximados en el modelo base (11,96 B); metadatos del Hub para este checkpoint: 2.622.094.384 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | FITQ 2.0 (Fewest-Instruction Trellis Quantisation) a 2,5 bpw; 328 matrices de texto; 3,51 bpw efectivos en shard |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 (con `license_link` a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (shards FITQ 2.0 de 5,25 GB); libreria exllamav3; compatibilidad declarada con ExLlamaV3 CUDA, TensorFold v1.4.10 y runtimes Metal/NAX |

## Arquitectura y entrenamiento

La informacion disponible describe el modelo base google/gemma-4-12B-it como un modelo de Google de 11,96 mil millones de parametros que acepta texto, imagen y audio como entrada y con contexto de 262.144 tokens. No se detalla en la informacion proporcionada la arquitectura interna del transformer (capas, dimensiones, atencion) ni los datos de entrenamiento (tokens, composicion del dataset, uso de RLHF o DPO), que quedan como no disponibles.

La innovacion tecnica de esta publicacion es la cuantizacion. FITQ (Fewest-Instruction Trellis Quantisation) es un formato y cuantizador abierto de Morrowmake (especificacion del formato bajo CC BY 4.0, cuantizador bajo Apache-2.0). Emplea codificacion de trellis: en lugar de redondear cada peso de forma independiente, almacena los pesos en grupos donde cada simbolo depende de sus vecinos, lo que preserva mas precision a igual numero de bits, especialmente por debajo de 4 bpw. Ademas, FITQ 2.0 decodifica 4, 8 o 16 pesos en un solo paso con aritmetica entera de 32 bits, reduciendo el coste de instrucciones por peso respecto a formatos trellis anteriores. En este checkpoint la asignacion de codigos es heterogenea: `fitq_fq2` (184 matrices), `fitq_q2k3p5` (46) y `fitq_fq3` (44). El autor reporta PPL de 25,6430 frente a 20,8800 de referencia BF16, KLD media 0,6411, mediana 0,3382 y p90 1,5514.

## Capacidades

- Generacion de texto conversacional en modo instruct/chat (pipeline `image-text-to-text`, tag `conversational`).
- Comprension de imagen y audio como entradas multimodales, segun el modelo base.
- Ventana de contexto de 262.144 tokens, adecuada para documentos largos y conversaciones extensas.
- Razonamiento y resolucion de problemas en contexto de evaluacion: la model card recoge resultados de 10 items por tarea para el base a este bit rate (LCB 2/10, MATH 3/10, MMLU 4/10, IFEval 4/10).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: la tarjeta remite a un fichero AGENTS.md para configuracion, pero no detalla capacidades de agente.
- Capacidades multilingues: no disponibles (idiomas del repositorio no indicados).
- Capacidad especial de cuantizacion: checkpoint padre del que se derivan los engine packs de este bit rate.

## Casos de uso

- Investigacion de cuantizacion extrema: este checkpoint es el padre de los engine packs a 2,5 bpw y sirve para reproducir y comparar la curva de degradacion (KLD 0,6411 frente a 0,0703 a 4,5 bpw) en estudios de compresion de pesos.
- Prototipado rapido de aplicaciones de chat multimodal con imagen y audio en entornos con VRAM muy limitada, donde la prioridad es disponer de 262.144 tokens de contexto antes que de maxima fidelidad.
- Generacion de codigo en entornos de demostracion y pruebas internas, dado el throughput de hasta 112,1 tok/s en codigo sobre RTX 5070 Ti 16 GB con `s8`, sin usarlo como modelo unico en pipelines criticos.
- Evaluacion de formatos trellis: frente a GGUF/AWQ convencionales, permite medir en hardware consumer el efecto de la cuantizacion por debajo de 4 bpw con aritmetica entera de 32 bits.
- Despliegue en placas unificadas (DGX Spark GB10, AMD Strix Halo con 128 GB UMA): la matriz de compatibilidad incluye runtimes kernel-verified y HIP, lo que permite ejecutar el modelo en sistemas sin GPU discreta de gran VRAM.
- Asistencia conversacional sobre documentos extensos (hasta 262.144 tokens): transcripciones, informes con figuras o material de audio, siempre con revision humana por la tasa de alucinacion esperable en este tier de compresion.
- Experimentacion con plataformas Apple Silicon: la tarjeta menciona TensorFold v1.4.10 Metal y decodificacion NAX, aunque el estado se marca como "untested".

## Benchmarks y rendimiento

Datos de la model card para este checkpoint (evaluaciones de 10 items en el modelo base a este bit rate) y metricas de cuantizacion:

| Metrica | Valor |
|---|---|
| PPL (FITQ 2.5 bpw) | 25,6430 |
| PPL referencia BF16 | 20,8800 |
| KLD media | 0,6411 |
| KLD mediana | 0,3382 |
| KLD p90 | 1,5514 |
| Uniform 4K (base model) | 32,5 % (13/40) |
| LCB | 2/10 |
| MATH | 3/10 |
| MMLU | 4/10 |
| IFEval | 4/10 |
| Throughput RTX 5070 Ti 16 GB `s8` | 91,0 tok/s prosa / 112,1 tok/s codigo |
| Throughput RTX 5060 Ti 16 GB `s8` | 54,9 tok/s prosa / 67,7 tok/s codigo |
| Kernel opt2 | 1.283,0 GB/s |

No se han publicado resultados detallados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el peso ocupa 4,95 GiB (5,31 GB en 20 ficheros); el autor recomienda unos 8,6 GiB si se quiere usar el tier de 4,5 bpw, y advierte de que el total de ficheros es tamano de descarga, no requisito de memoria (hay que sumar cache de contexto y buffers del motor).
- GPU probadas: RTX 5070 Ti y RTX 5060 Ti 16 GB (`sm_120`) con `exllamav3_ext`/`opt2`; DGX Spark GB10 y RTX 3090 (`sm_121a/86`) con `opt2` compilado (495,9 / 678,1 GB/s, 18/18 paridad).
- Cabe en GPU consumer de 16 GB (RTX 5060 Ti, RTX 5070 Ti) segun los datos del autor.
- Otras plataformas: Apple Silicon con TensorFold v1.4.10 Metal (no probado por el autor); AMD Strix Halo con 128 GB UMA mediante `.faf`/`-STRATA` HIP (`.faf` al 95 %, 52,6/81,0 tok/s, B=16 176,3; STRATA 85 %/82,5 %).
- Opciones de despliegue: ExLlamaV3 CUDA, constructores nativos, TensorFold v1.4.10 (Metal/NAX) y runtimes HIP. No se declara soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 91,0 tok/s en prosa y 112,1 tok/s en codigo sobre RTX 5070 Ti; 54,9/67,7 tok/s sobre RTX 5060 Ti; kernel opt2 a 1.283,0 GB/s. En la tarjeta se cita tambien 146,6 tok/s en GB10 C12.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Compresion / precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-12B-it-FITQ2-2.5bpw (este) | 11,96 B (base) | 262.144 | 2,5 bpw, KLD 0,6411, 32,5 % | apache-2.0 | Repo de 143 descargas, 0 likes |
| Gemma-4-12B-it-FITQ2-4.5bpw | 11,96 B (base) | 262.144 | 4,5 bpw, KLD 0,0703, 80,0 % | apache-2.0 | Repo de abliter8-ai |
| Gemma-4-12B-it-Heretic-FITQ2-4.5bpw | 11,96 B (base) | 262.144 | 4,5 bpw, 82,5 % | apache-2.0 | Repo de abliter8-ai |
| google/gemma-4-12B-it | 11,96 B | 262.144 | BF16 (referencia PPL 20,8800) | Licencia Gemma 4 | Checkpoint oficial de Google |

No se dispone de datos de otros formatos de cuantizacion (GGUF, AWQ) para realizar una comparativa mas amplia en la informacion proporcionada.

## Limitaciones y advertencias

- La KLD de 0,6411 y el PPL de 25,6430 frente a 20,8800 en BF16 indican una degradacion notable de calidad; el propio autor recomienda el tier de 4,5 bpw para tareas que requieren precision.
- Resultados de evaluacion bajos en el base a este bit rate: LCB 2/10, MATH 3/10, MMLU 4/10, IFEval 4/10 (32,5 % global en Uniform 4K). Riesgo alto de respuestas inexactas y de alucinacion.
- No hay ninguna ejecucion registrada en el registro del autor para esta revision: las cifras proceden de una revision anterior y no estan re-medidas.
- Idiomas soportados no disponibles; pueden existir sesgos propios del modelo base, no documentados en la informacion proporcionada.
- La licencia del repositorio se declara como apache-2.0, pero el enlace de licencia apunta a la licencia oficial de Gemma 4 de Google; conviene verificar las condiciones reales de uso comercial antes de desplegar.
- No se declara soporte de tool calling, agentes ni function calling en la informacion disponible; el README remite a AGENTS.md para configuracion.
- Plataformas Apple Silicon sin probar por el autor ("untested").
- El checkpoint esta pensado para motores exllamav3 y constructores nativos; no se documenta compatibilidad con llama.cpp, Ollama, vLLM o TGI.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/abliter8-ai/Gemma-4-12B-it-FITQ2-2.5bpw
- Revision de ficheros: https://huggingface.co/abliter8-ai/Gemma-4-12B-it-FITQ2-2.5bpw/tree/3eb39d5890298fa947d2652a2b7b5a995f89be6e
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Revision del modelo base: https://huggingface.co/google/gemma-4-12B-it/tree/43c9d014b2
- Coleccion FITQ2 Gemma 4: https://huggingface.co/collections/abliter8-ai/fitq2-gemma-4-6b2e619516faac3c93666643
- Cuantizador FITQ de Morrowmake: https://github.com/Morrowmake/fitq
- Checkpoint de 4,5 bpw recomendado: https://huggingface.co/abliter8-ai/Gemma-4-12B-it-FITQ2-4.5bpw
- Variante Heretic 4,5 bpw: https://huggingface.co/abliter8-ai/Gemma-4-12B-it-Heretic-FITQ2-4.5bpw
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Fichero AGENTS.md: https://huggingface.co/abliter8-ai/Gemma-4-12B-it-FITQ2-2.5bpw/blob/main/AGENTS.md
- Imagen de portada citada en la tarjeta: https://artifacts.abliter8.ai/a8-github/fitq2-card-gemma4.png
