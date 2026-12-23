# Grawnch/Qwen4-35B-A3B-3.95bpw-WV8-Weave

## Resumen

Grawnch/Qwen4-35B-A3B-3.95bpw-WV8-Weave es una cuantizacion de terceros del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario Grawnch. Utiliza el formato propietario Weave WV-v8.0, que combina cuantizacion mixta QTIP-V2 en los expertos enrutados del MoE, capas densas en SWZ8, embeddings en BF16 sin perdida y una torre de vision cuantizada en SWZ8. El objetivo es reducir el peso en disco y en VRAM hasta unos 20,09 GiB en CUDA, de modo que el modelo pueda ejecutarse en GPUs de 24 GB como la RTX 4090 o la RTX 5090.

El modelo base es un MoE multimodal de 56,82B parametros totales, de los cuales 20,5B corresponden a una tabla de embeddings por capa (PLE) que se mantiene fuera de la VRAM mediante mmap desde disco. El checkpoint incluye ademas un drafter DFlash2 para decodificacion especulativa y soporta inferencia en CUDA, Vulkan y CPU pura mediante el runtime wv_runtime. Su relevancia actual radica en que permite servir un modelo de esta escala con calidad cercana al BF16 en hardware de consumo, aunque a costa de depender de un runtime no estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (40 capas GDN/QSA, 256 expertos con top-8) + torre de vision de 27 bloques |
| Parametros totales | 56,82B (incluye 20,5B de tabla PLE y torre de vision) |
| Parametros activos | no disponible (top-8 de 256 expertos, sin cifra oficial de activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Weave WV-v8.0: QTIP-V2 V2_IRW8x4_S2 L=16 (3,951 bpw en MoE), SWZ8 (~8,5 bpw en capas densas y vision), BF16 en embeddings, SWZ4 en drafter DFlash2, ple_q8_0 y ple_amax_lut4 en tabla PLE |
| Idiomas soportados | no disponible (se evaluan textos en zh, ja, de, es, fr y en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (42 shards de nucleo + ficheros separados de embeddings, vision, drafter y PLE) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE multimodal con 40 capas que alternan atencion GDN y QSA, 256 expertos enrutados con seleccion top-8 y expertos compartidos. Grawnch no reentrena el modelo: aplica una cuantizacion post-entrenamiento en el formato Weave WV-v8.0. Los expertos enrutados se comprimen con QTIP-V2 a 3,951 bits por peso en promedio, con asignacion mixta de bits entre 3 y 5; las capas densas (GDN, QSA, expertos compartidos y lm_head) se mantienen a 100% SWZ8 (~8,5 bpw), y los embeddings de tokens se conservan en BF16 sin perdida.

La tabla PLE de 20,5B parametros, que dominaria el uso de memoria, se almacena en dos ficheros (ple_q8_0 y ple_amax_lut4) que se acceden mediante mmap sin copia desde disco, con 0 VRAM ocupada. El checkpoint incluye un drafter DFlash2 en SWZ4 para decodificacion especulativa con paridad exacta 96/96, y una torre de vision de 27 bloques cuantizada en SWZ8. La evaluacion de la model card se realizo midiendo la divergencia KL frente a los logits BF16 del modelo original en 81.864 posiciones reservadas, sin solapamiento de 12-gramas con el conjunto de calibracion.

## Capacidades

- Generacion de texto y razonamiento en conversaciones multi-turno.
- Generacion de codigo en Python, Rust, C++, TypeScript, SQL y Go, con evaluacion en LiveCodeBench v6 Hard.
- Razonamiento matematico, con PPL de 2,1082 en el conjunto de matematicas reservado.
- Capacidad multimodal de imagen a texto (pipeline image-text-to-text) mediante la torre de vision SWZ8, verificada con una prueba VQA.
- Soporte de tool calling y salida estructurada JSON, con KLD de 0,08184 en el dominio JSON/tool-call.
- Multilinguee: se evaluan textos en chino, japones, aleman, espanol y frances.
- Decodificacion especulativa integrada con el drafter DFlash2 para acelerar la generacion.
- Ejecucion en CUDA (incluida Blackwell sm_120), Vulkan 1.3 y CPU pura con AVX-512.

## Casos de uso

- Asistente de codigo en local para equipos con una unica GPU de 24 GB: el checkpoint cabe en 20,09 GiB en CUDA y mantiene un 96,76% de Top-1 en codigo Python reservado, adecuado para autocompletado y generacion de funciones en entornos sin acceso a la nube.
- Atencion al cliente automatizada con salida estructurada: el soporte de tool calling y el buen comportamiento en JSON (94,84% de Top-1) permiten encadenar llamadas a APIs de pedidos o tickets desde un servidor con GPU de consumo.
- Analisis de documentos con imagenes: la torre de vision integrada permite extraer informacion de capturas, formularios o graficos y responder preguntas sobre ellos sin un modelo de vision adicional.
- Generacion de codigo en pipelines de CI/CD: la decodificacion especulativa DFlash2 alcanza 814,6 tok/s en RTX PRO 6000, lo que permite revisiones de codigo o generacion de tests dentro de un flujo automatizado.
- Despliegue en servidores sin GPU: la ejecucion en CPU pura con EPYC 9654 AVX-512 alcanza 43 tok/s en generacion y 175,6 tok/s de prefill, suficiente para tareas por lotes o entornos de desarrollo.
- Evaluacion de investigacion sobre cuantizacion extrema: el checkpoint publica KLD, PPL y Top-1 por dominio frente al BF16 original, lo que lo convierte en una referencia reproducible para estudiar el impacto de cuantizaciones sub-4 bits en modelos MoE.
- Procesamiento multilingue en local: con 92,03% de Top-1 en prosa en ja, de, es y fr, puede usarse para traduccion o resumen en entornos con requisitos de privacidad.

## Benchmarks y rendimiento

Evaluacion de fidelidad frente a los logits BF16 del modelo base (81.864 posiciones reservadas):

| Dominio | Posiciones | KLD | PPL | Top-1 |
|---|---:|---:|---:|---:|
| WikiText-2 Test | 16.376 | 0,04535 | 6,7275 | 91,29% |
| C4 Validation | 16.376 | 0,02915 | 11,4122 | 91,99% |
| Math Held-Out | 8.184 | 0,03599 | 2,1082 | 95,58% |
| Code Held-Out (Python) | 8.184 | 0,02774 | 1,9895 | 96,76% |
| Media 4 dominios | 49.120 | 0,03546 | 5,3982 | 93,15% |
| Prosa en chino | 8.188 | 0,06210 | 11,7890 | 89,61% |
| Prosa multilingue (JA/DE/ES/FR) | 8.188 | 0,04015 | 7,8195 | 92,03% |
| Codigo Rust | 4.092 | 0,02969 | 3,1776 | 94,48% |
| Codigo C++ | 4.092 | 0,01683 | 2,5274 | 96,65% |
| TypeScript / SQL / Go | 4.092 | 0,00880 | 1,9331 | 97,78% |
| JSON / Tool-Call | 4.092 | 0,08184 | 1,8321 | 94,84% |
| Media 6 dominios OOD | 32.744 | 0,04271 | 4,7096 | 93,38% |
| Media combinada 10 dominios | 81.864 | 0,03836 | no disponible | no disponible |

Rendimiento en LiveCodeBench v6 Hard (12x2, xhigh, limite de 49.152 tokens):

| Metrica | Cuantizado WV8 | BF16 original |
|---|---:|---:|
| pass@1 | 33,3% (8/24) | 25,0% |
| pass@2 | 41,7% (5/12) | 25,0% |
| Precision en problemas terminados | 88,9% (8/9) | 66,7% |

Velocidad segun la model card (wv_runtime >= v1.5.33):

| Backend | Generacion B=1 | Con DFlash2 | Prefill PF-512 / PF-2048 |
|---|---:|---:|---:|
| CUDA Blackwell (RTX PRO 6000) | 245,9 tok/s | 814,6 tok/s | 16.182 / 29.209 tok/s |
| Vulkan 1.3 (RTX 6000 Ada) | 122,5 tok/s | 170,5 tok/s | 2.432 / 3.919 tok/s |
| CPU (48c EPYC 9654 AVX-512) | 43,00 tok/s | no disponible | 175,6 tok/s (PF-512) |

## Requisitos de hardware

- VRAM en inferencia: 20,09 GiB en CUDA y 18,51 GiB en Vulkan con n_cold_in_ram=0 y la tabla PLE en mmap desde disco.
- Reparto de memoria: MoE 14,88 GiB, nucleo denso 2,06 GiB, embeddings BF16 0,95 GiB, torre de vision 0,56 GiB (carga diferida, opcional con --no-vision) y drafter DFlash2 0,40 GiB.
- Tabla PLE: 10,73 GiB (ple_amax_lut4) o 20,27 GiB (ple_q8_0), residente en disco mediante mmap; requiere almacenamiento rapido para no penalizar la latencia.
- Tamano en disco del nucleo: 18,47 GiB en 42 shards safetensors; el repositorio completo ocupa 54,2 GB.
- GPUs objetivo: RTX 4090, RTX 3090, RTX 5090 y RTX PRO 6000 con 24 GB o mas; en Vulkan se cita la RTX 6000 Ada.
- GPU de consumo: si cabe en GPUs de 24 GB; no cabe en GPUs de 16 GB o menos.
- Despliegue: runtime propietario wv_runtime >= v1.5.33 con binarios wv-serve para CUDA sm_60 a sm_120a, Vulkan 1.3 y CPU AVX-512; no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Throughput: hasta 814,6 tok/s con DFlash2 en RTX PRO 6000 y 170,5 tok/s en RTX 6000 Ada; en CPU, 43 tok/s de generacion.

## Comparativa con modelos similares

| Modelo | Parametros | VRAM CUDA | KLD ALL-10 | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Qwen4-35B-A3B-2.10bpw-Weave | 56,82B (base) | 10,91 GiB | 0,15150 | apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-2.95bpw-Weave | 56,82B (base) | 14,77 GiB | 0,07025 | apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-3.95bpw-WV8-Weave | 56,82B (base) | 20,09 GiB | 0,03836 | apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (BF16) | 56,82B | no disponible (referencia) | 0 (referencia) | apache-2.0 | Hugging Face |

La comparativa se limita a la propia familia Weave y al modelo base, ya que no se dispone de datos de otros modelos cuantizados equivalentes en la informacion proporcionada. Dentro de la familia, cada escalon de bpw reduce la KLD aproximadamente a la mitad a cambio de entre 3 y 5 GiB adicionales de VRAM.

## Limitaciones y advertencias

- Requiere el runtime propietario wv_runtime >= v1.5.33; no es compatible con herramientas estandar como vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad y crea dependencia de un unico mantenedor.
- La cuantizacion introduce degradacion medible: KLD de 0,03836 en la media de 10 dominios y de 0,08184 en JSON/tool-call, el dominio con peor fidelidad.
- El rendimiento en chino es inferior al de otros dominios (KLD de 0,06210, Top-1 de 89,61%), por lo que no es recomendable para tareas exigentes en ese idioma.
- La tabla PLE se lee desde disco por mmap; un almacenamiento lento o compartido puede aumentar la latencia de forma significativa.
- El checkpoint es un derivado de terceros con 53 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni auditoria independiente.
- La licencia apache-2.0 se hereda del modelo base, pero conviene verificar las condiciones del runtime y de los formatos Weave antes de un uso comercial.
- No se publican datos de sesgos, longitud de contexto efectiva ni evaluaciones de seguridad; como cualquier modelo generativo, presenta riesgo de alucinacion, especialmente en tool calling y salida JSON.
- Los resultados de LiveCodeBench con 24 muestras tienen un intervalo de confianza amplio; las cifras superiores al BF16 original deben interpretarse con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/Grawnch/Qwen4-35B-A3B-3.95bpw-WV8-Weave
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 12 GB: https://huggingface.co/Grawnch/Qwen4-35B-A3B-2.10bpw-Weave
- Variante 16 GB: https://huggingface.co/Grawnch/Qwen4-35B-A3B-2.95bpw-Weave
