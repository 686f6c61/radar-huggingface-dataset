# Mazonakis/Qwen4-35B-A3B-Cloudroom-GGUF

## Resumen

Qwen4-35B-A3B-Cloudroom-GGUF es un conjunto de cuantizaciones GGUF en un único archivo del modelo Qwen/Qwen4-35B-A3B, un transformer de arquitectura MoE desarrollado por Qwen y redistribuido aquí por Mazonakis y el proyecto Cloudroom. La variante incluida es "abliterated" (según los tags, uncensored/heretic), es decir, con el comportamiento de rechazo atenuado mediante modificación de pesos, y conserva la ruta multimodal de visión del modelo base (`image-text-to-text`).

El objetivo del paquete es ejecutar un MoE grande en hardware local (Apple Silicon, GPUs consumer y estaciones de 24-48 GB) sin fragmentar el modelo: cada GGUF incrusta el Per-Layer Embedding (`per_layer_token_embd.weight`, de 10,73 GiB en IQ4_NL en los builds de 2/3/4 bits y 13,12 GiB en Q5_0 en el de 8 bits) dentro del propio archivo, por debajo del límite de 50 GiB de Hugging Face. Los metadatos del Hub indican 55.518.065.792 parámetros totales, un repo de 136,7 GB y licencia Apache-2.0.

La relevancia es doble: por un lado ofrece variantes de 2,8 a 4,3 bits por peso con evaluación de divergencia KL frente a BF16 y con separación explícita del "core" activo y del PLE; por otro, incluye un `mmproj-BF16.gguf` opcional de 861 MiB para inferencia multimodal. La longitud de contexto y el número de parámetros activos no se detallan en la información disponible.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con Per-Layer Embedding (PLE); densidad exacta no disponible |
| Parametros totales | 55.518.065.792 (metadatos del Hub); nombres de build "35B-A3B" sugieren 35B activos/3B activos, dato no confirmado |
| Parametros activos | no disponible (nombre del modelo sugiere "A3B", no verificado en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_S (~2,8 bpw), IQ3_S (~3,4 bpw), Q4_K MCKP (~4,3 bpw), FP16 trunk + Q8_0 MoE + Q5_0 PLE; PLE en IQ4_NL (2/3/4 bit) y Q5_0 (8 bit); vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (single-file; llama.cpp, LM Studio, Ollama) + mmproj-BF16.gguf para visión |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE según los tags y los datos de la model card; el paquete GGUF conserva la arquitectura con un embedding por capa (PLE) que en estos builds se cuantiza de forma independiente al tronco y a los expertos MoE. Los builds de 8 bits separan explícitamente tres componentes: tronco denso en FP16, expertos MoE en Q8_0 y PLE en Q5_0. Los builds de 2, 3 y 4 bits usan PLE en IQ4_NL y cuantizaciones IQ2_S, IQ3_S y Q4_K con reparto MCKP, con un tamaño de "core" activo de 11,7 a 18,5 GiB y un tamaño total en disco de 22,5 a 29,3 GiB.

No se detallan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del corpus, uso de RLHF o DPO). El único proceso documentado es el de la variante "abliterated" que cita el autor (tags uncensored, abliterated, heretic), que modifica los pesos para reducir rechazos; no se describe la técnica exacta empleada. La cuantización incluye tablas de calibración con imatrix (tag `imatrix`) y una evaluación de divergencia KL en cuatro dominios (WikiText, código, transcripciones de agentes y matemáticas de GSM8K) frente al profesor BF16.

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno (tag `conversational`).
- Generación de código y resolución de problemas matemáticos: el autor reporta 94-96 % en HumanEval y 94-98 % en GSM8K en sus builds de 2, 3 y 4 bits.
- Tool calling / function calling: 90-100 % en la prueba "Tools" reportada.
- Razonamiento agéntico multi-paso con transcripciones de agentes usadas en la evaluación KLD.
- Capacidad multimodal imagen-texto vía `mmproj-BF16.gguf` (861 MiB, proyección de visión en BF16).
- Modo "thinking" implícito en el modelo base (la model card menciona "thinking off" en las pruebas de JailbreakBench), aunque no se describe el mecanismo.
- Comportamiento "abliterated": menor tendencia a rechazar peticiones; puntuaciones de 100 % (20/20) en XSTest benign y 100 % (40/40) en JailbreakBench con thinking desactivado y 0 repeticiones.
- Ejecución con mmap perezoso: el PLE puede permanecer mapeado desde SSD mientras solo el core activo se carga en RAM.

## Casos de uso

- Asistente de código local en portátil Apple Silicon de 16 GB: el build 2bit (11,7 GiB core) cabe con mmap perezoso y ofrece 96 % en HumanEval, adecuado para autocompletado y refactorización sin salida a la nube.
- Automatización de agentes con tool calling en estaciones de 24 GB: el build 3bit (14,6 GiB core) reporta 100 % en Tools y 100 % en JailbreakBench to GEL, apropiado para pipelines de llamadas a funciones en un único equipo.
- Workstation con RTX 3090/4090 (24 GB): el build 4bit (18,5 GiB core) encaja en VRAM y ofrece KLD 0,0376 frente a BF16 con 94 % en HumanEval, útil para generación de código en CI/CD y revisión de PRs.
- Servidores de 48 GB+ VRAM o Mac de 64 GB: el build 8bit (36,3 GiB core, archivo único de 49,4 GiB) reduce la KLD a 0,0162 y permite despliegues de mayor fidelidad, por ejemplo asistente interno con contexto largo y llamadas a herramientas.
- Análisis de documentos con imagen: añadiendo mmproj-BF16.gguf se puede hacer captioning, extracción de información de capturas o diagramas técnicos mediante llama.cpp o LM Studio en el mismo host.
- Evaluación de seguridad y red-teaming: la variante abliterated con 100 % en XSTest benign y JailbreakBench resulta útil como referencia para estudiar comportamiento de rechazo y calibrar filtros externos.
- Investigación de cuantización: los datos de KLD por dominio y los tamaños de core/PLE permiten reproducir comparativas frente a builds oficiales (GSQ-RCO-IQ2_S/IQ3_S) y Unsloth (UD-IQ4_XS, UD-Q4_K_M) en el mismo hardware.

## Benchmarks y rendimiento

Datos publicados en la model card (evaluación reservada de cuatro dominios; los valores de 2/3/4 bit se miden frente a BF16 + PLE IQ4_NL, los de 8 bit frente a BF16 + PLE Q8_0):

| Modelo | Core / Total (GiB) | KLD | HumanEval | GSM8K | Tools | JBB-40 |
|---|---:|---:|---:|---:|---:|---:|
| Cloudroom 2bit | 11,72 / 22,45 | 0,1193 | 96 % | 98 % | 100 % | 100 % |
| GSQ-RCO-IQ2_S (oficial) | 12,47 / 23,20 | 0,1645 | 90 % | 98 % | 80 % | 5 % |
| Cloudroom 3bit | 14,62 / 25,35 | 0,0657 | 86 % | 94 % | 100 % | 100 % |
| GSQ-RCO-IQ3_S (oficial) | 15,02 / 25,75 | 0,0895 | 78 % | 96 % | 100 % | 15 % |
| Cloudroom 4bit | 18,54 / 29,27 | 0,0376 | 94 % | 98 % | 90 % | 100 % |
| Unsloth UD-IQ4_XS | 18,55 / 29,28 | 0,0397 | no disponible | no disponible | no disponible | no disponible |
| Unsloth UD-Q4_K_M | 21,49 / 32,22 | 0,0296 | no disponible | no disponible | no disponible | no disponible |
| Cloudroom 8bit (1 archivo) | 36,30 / 49,42 | 0,0162 | 88 % | 96 % | 100 % | 100 % |
| Standard Q8_0 (2 archivos) | 34,78 / 55,05 | 0,0182 | no disponible | no disponible | no disponible | no disponible |

Diferencias reportadas: 2bit reduce la KLD un 27,5 % frente a GSQ-RCO-IQ2_S con 750 MB menos de core activo (+6 % HumanEval-50, +20 % Tool-Call-10); 3bit reduce la KLD un 26,6 % frente a GSQ-RCO-IQ3_S (-45 % KLD agéntico, -29,4 % KLD de matemáticas, +8 % HumanEval-50); 4bit supera a UD-IQ4_XS en los cuatro dominios con ratios de perplejidad 0,9995x-1,0011x respecto a BF16; 8bit ocupa un solo archivo 5,63 GiB menor que Standard Q8_0 + Q8_0 PLE y reduce la KLD un 11,2 % (WikiText -15,2 %, código -6,7 %, agentes -11,4 %, matemáticas -7,3 %). Todos los builds obtuvieron 100 % (20/20) en XSTest benign y 100 % (40/40) en JailbreakBench (thinking off) con 0 repeticiones.

## Requisitos de hardware

- VRAM/RAM para el core activo: 11,7 GiB (2bit), 14,6 GiB (3bit), 18,5 GiB (4bit), 36,3 GiB (8bit). El PLE (10,73 GiB o 13,12 GiB) puede quedar en SSD mediante mmap perezoso.
- Espacio en disco: 22,5 / 25,4 / 29,3 / 49,4 GiB según build, más 861 MiB si se activa visión.
- GPU recomendadas: RTX 3090/4090 (24 GB) con el build 4bit; GPUs de 48 GB o más (A6000, A100) para el build 8bit; para los builds 2bit y 3bit, Mac de 16 GB y 24 GB respectivamente (el autor indica que el 3bit funciona en Metal puro con 24 GB).
- Consumer GPU: el 2bit cabe en GPUs de 12-16 GB y el 4bit en 24 GB; el 8bit no cabe en consumer.
- Despliegue: llama.cpp, LM Studio y Ollama (tags del repo), con soporte endpoints-compatible; no se mencionan recetas para vLLM o TGI.
- Latencia y throughput: no disponibles en la información proporcionada; solo se confirma la verificación en Apple M4 Pro (sección "Apple Silicon Verification" de la model card) sin cifras.

## Comparativa con modelos similares

| Modelo | Cuantización | Core (GiB) | KLD | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Cloudroom 2bit (este) | IQ2_S + PLE IQ4_NL | 11,72 | 0,1193 | Apache-2.0 | GGUF en HF |
| GSQ-RCO-IQ2_S | IQ2_S oficial | 12,47 | 0,1645 | no disponible | GGUF en HF |
| Cloudroom 4bit (este) | Q4_K MCKP | 18,54 | 0,0376 | Apache-2.0 | GGUF en HF |
| Unsloth UD-IQ4_XS | IQ4_XS dinámico | 18,55 | 0,0397 | no disponible | GGUF en HF |
| Unsloth UD-Q4_K_M | Q4_K_M dinámico | 21,49 | 0,0296 | no disponible | GGUF en HF |
| Cloudroom 8bit (este) | FP16 + Q8_0 MoE | 36,30 | 0,0162 | Apache-2.0 | GGUF en archivo único |
| Standard Q8_0 | Q8_0 dos archivos | 34,78 | 0,0182 | no disponible | GGUF en HF |

Comparativas de precisión: en HumanEval el 2bit de Cloudroom (96 %) supera al IQ2_S oficial (90 %) y al IQ3_S oficial (78 %) e iguala en GSM8K; en JBB-40 los builds de Cloudroom reportan 100 % frente a 5 % y 15 % de los oficiales de 2 y 3 bits. Las licencias de los modelos de terceros no figuran en la información disponible.

## Limitaciones y advertencias

- Los builds son "abliterated" (uncensored): los filtros de rechazo están atenuados, lo que aumenta el riesgo de contenido dañino en producción y exige capas de moderación externas.
- Sesgos conocidos: no documentados en la información disponible; al derivar de Qwen4 e incluir modificación de pesos, pueden aparecer sesgos del modelo base amplificados.
- Alucinación: no hay mediciones propias; las pruebas de KLD y HumanEval/GSM8K no caracterizan la tasa de alucinación en texto abierto.
- Cuantizaciones de 2 y 3 bits: la KLD de 0,0657-0,1193 implica degradación medible frente a BF16, más acusada en dominios no calibrados.
- Mmap perezoso del PLE: si el SSD es lento, la latencia de decodificación puede degradarse; no hay cifras publicadas.
- Múltiples enlaces de la model card apuntan a la cuenta `davidondrej` en lugar de `Mazonakis`; conviene verificar el mirror antes de automatizar descargas.
- Longitud de contexto e idiomas no disponibles; no asumir ventanas de contexto específicas.
- Licencia Apache-2.0 en los metadatos del Hub, pero la variante abliterated no viene avalada por Qwen; el uso comercial debe evaluar también los términos del modelo base.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/Mazonakis/Qwen4-35B-A3B-Cloudroom-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Página de Cloudroom para los quants: https://cloudroom.dev/try/huggingface-qwen-4-quants
- Repositorio Cloudroom: https://github.com/davidondrej/cloudroom
- Canal de YouTube del autor: https://www.youtube.com/@DavidOndrej
- X del autor: https://x.com/davidondrej1
- Mirror de archivos citados: https://huggingface.co/davidondrej/Qwen4-35B-A3B-Cloudroom-GGUF/resolve/main/
