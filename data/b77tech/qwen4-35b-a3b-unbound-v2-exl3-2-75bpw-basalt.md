# b77tech/Qwen4-35B-A3B-Unbound-v2-EXL3-2.75bpw-Basalt

## Resumen

`b77tech/Qwen4-35B-A3B-Unbound-v2-EXL3-2.75bpw-Basalt` es un paquete de cuantización en formato `.basalt` del modelo multimodal Qwen4-35B-A3B en su variante sin censura Unbound v2.0, desarrollada por nokeep labs sobre la arquitectura MoE de Qwen (Alibaba Cloud). El paquete lo publica el usuario b77tech y está pensado para ejecutarse en GPUs NVIDIA Blackwell (`sm_120`) con solo 12 GB de VRAM mediante el motor de inferencia Basalt.

La cuantización emplea EXL3 a 2.75 bits por peso de media con el codebook `mul1`, aplicando una receta de bits variable: 3.0 bpw en 20 capas clave (capas adyacentes a PLE, las 10 capas de atención completa QSA y capas GDN finales) y 2.5 bpw en 20 capas GDN intermedias. Las proyecciones no-expertas y los expertos compartidos se mantienen a 6 bpw, y `lm_head` queda en BF16 antes de convertirse a `Q8_0`.

El resultado es un único archivo `.basalt` de 26.53 GiB que incluye codificador de visión, tabla PLE en `IQ4_NL` y un drafter DFlash 2 para decodificación especulativa. Su relevancia radica en hacer viable un MoE multimodal de 35B parámetros totales en hardware de consumo, con contexto declarado de hasta 131.072 tokens (y hasta 600.064 tokens en KV int8 según el autor).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE multimodal (transformer con capas GDN y capas de atención completa QSA), con codificador de visión ViT |
| Parámetros totales | 35B (según el nombre del modelo) |
| Parámetros activos | 3B (según el nombre del modelo) |
| Longitud de contexto | 131.072 tokens configurados en la verificación; hasta 600.064 tokens declarados con KV int8 |
| Tipos de cuantización | EXL3 2.75 bpw (codebook `mul1`) en expertos enrutados; 6 bpw en proyecciones no-expertas y expertos compartidos (reconstruido a `Q6_K`); `lm_head` en BF16 convertido a `Q8_0`; tabla PLE en `IQ4_NL` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (paquete de 15 secciones; empaquetado por Basalt a partir de EXL3) |

## Arquitectura y entrenamiento

El modelo base `Qwen/Qwen4-35B-A3B` es un Mixture-of-Experts multimodal con 35B parámetros totales y 3B activos por token, con un codificador de visión ViT y 40 capas que alternan capas GDN (atención lineal o de estado recurrente, según la nomenclatura del pack) y 10 capas de atención completa QSA. Incluye además una tabla PLE (n-gram) de embeddings posicionales/lexicales y un cabezal MTP en la versión original.

La variante `nokeepai/Qwen4-35B-A3B-Unbound` v2.0 es un fine-tune sin censura (refusals eliminados) publicado por nokeep labs; los detalles del dataset de fine-tuning, el número de tokens y si se usó RLHF o DPO no están disponibles en la información proporcionada.

La cuantización se realizó con ExLlamaV3 v1.7.6 en una A100-SXM4-40GB (~5 h), con calibración de ~655K tokens (`-cr 320 -cc 2048`), Hessian ponderada por enrutado de expertos (`-mae 0.01 -mar 262144`), `--out_scales auto` y `--scaled_hessian`. El empaquetado final se hizo con `jesdga95/basalt tools/convert/convert.py` reutilizando secciones del pack `Qwen4-35B-A3B-Unbound-NVFP4.basalt` (tabla PLE `IQ4_NL`, ViT y drafter DFlash 2). La capa MTP heredada se omite; el drafter DFlash 2 se conserva completo y debe invocarse con `--drafter dflash2`.

## Capacidades

- Generación de texto y razonamiento multi-turno sobre ventanas de contexto muy largas.
- Comprensión de imágenes y texto (pipeline `image-text-to-text`, codificador ViT incluido).
- Capacidad de código y matemáticas heredada del base Qwen4 (no se documentan benchmarks concretos en la información disponible).
- Soporte multimodal imagen+texto a texto, con modo de visión dinámica (`--vision dynamic`).
- Decodificación especulativa mediante drafter DFlash 2.
- Modelo sin censura: rechazos eliminados por el fine-tune Unbound.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente o razonamiento multi-paso: no disponibles en la información proporcionada.

## Casos de uso

- Asistente multimodal en portátil con GPU Blackwell de 12 GB: el pack está verificado en una RTX 5070 Laptop con 6.359 de 10.240 expertos residentes en VRAM, permitiendo ejecutar un MoE de 35B en hardware de consumo con desbordamiento controlado a RAM (11,63 GiB con `--ple-io direct`).
- Procesamiento de documentos largos e imágenes: con contexto de 131.072 tokens se pueden analizar informes, contratos o capturas junto con texto extenso en una única pasada.
- Análisis de capturas y diagramas técnicos: el codificador ViT (0,84 GiB en el paquete) permite describir, resumir o extraer información de imágenes en flujos de soporte o documentación.
- Generación de código asistida en local: el MoE de 3B activos ofrece un coste de cómputo por token bajo, adecuado para autocompletado y revisión de código en entornos sin salida a internet.
- Investigación sobre alineación y modelos sin censura: la variante Unbound permite estudiar comportamientos sin rechazos en tareas de evaluación de seguridad o generación creativa sin filtros.
- Evaluación de cuantizaciones EXL3/Basalt: el paquete sirve como referencia reproducible (SHA-256 publicado) para comparar calidad frente a otros bpw o frente al BF16 original.
- Prototipado de agentes multimodales con decodificación especulativa: DFlash 2 reduce la latencia en generaciones largas sobre GPU de gama media.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: 12 GB de VRAM para ejecución con reparto de expertos (verificado en RTX 5070 Laptop, 12 GB, con `--vram-reserve-mib 700`), más 32 GB de RAM del sistema.
- GPU recomendadas: NVIDIA Blackwell `sm_120` (RTX 50xx) obligatoria para el motor Basalt v0.11.0+; el autor menciona que en GPUs de 16 GB o más se puede lograr mayor residencia de expertos o residencia completa en GPU.
- Cabe en GPU de consumo: sí, en GPUs Blackwell de 12 GB como la RTX 5070 Laptop verificada; también en RTX 5070, 5070 Ti, 5080 o superiores.
- Opciones de despliegue: motor Basalt (`basalt serve`), lanzado con `--kv int8 --max-context 131072 --ple-io direct --vision dynamic --drafter dflash2 --resident-experts`. Otros motores (vLLM, llama.cpp, Ollama, TGI) no soportan el formato `.basalt` según la información proporcionada.
- Latencia y throughput: no disponibles; el pack incluye drafter DFlash 2 para decodificación especulativa. Huella RAM del host: 11,63 GiB con `--ple-io direct`. Contexto máximo lanzable con KV int8: 600.064 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| b77tech/Qwen4-35B-A3B-Unbound-v2-EXL3-2.75bpw-Basalt | 35B (3B activos) | 131.072 configurados (hasta 600.064 en KV int8) | EXL3 2.75 bpw / `.basalt` | Apache 2.0 | Hugging Face (179 descargas) |
| nokeepai/Qwen4-35B-A3B-Unbound | 35B (3B activos) | no disponible | BF16 | Apache 2.0 + NOTICE | Hugging Face |
| nokeepai/Qwen4-35B-A3B-Unbound-Basalt (NVFP4) | 35B (3B activos) | no disponible | NVFP4 / `.basalt` | Apache 2.0 + NOTICE | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B (3B activos) | no disponible | safetensors BF16 | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Modelo sin censura (refusals eliminados): puede generar contenido sensible o inapropiado; requiere filtros y políticas de uso adicionales en producción.
- Riesgo de alucinación estándar en LLM; la cuantización agresiva a 2.75 bpw puede degradar calidad frente al BF16.
- Requiere GPU NVIDIA Blackwell (`sm_120`) y el motor Basalt v0.11.0+, lo que excluye GPUs anteriores (Ampere, Ada) y otros motores de inferencia.
- El drafter debe lanzarse siempre con `--drafter dflash2`; la capa MTP heredada se omite en este repack.
- Idiomas soportados no documentados en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se deben conservar los archivos `LICENSE` y `NOTICE` de los modelos upstream.
- El repositorio distribuye solo el paquete `.basalt` listo para usar; no es convertible a otros formatos sin las herramientas Basalt.
- El rendimiento medido (expertos residentes al 62,10% en arranque, 49,54% a 131K tokens) corresponde a una RTX 5070 Laptop concreta con 32 GB de RAM; en equipos con menos RAM el desbordamiento a memoria del host puede degradar la latencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/b77tech/Qwen4-35B-A3B-Unbound-v2-EXL3-2.75bpw-Basalt
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fine-tune Unbound v2.0: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Sitio de nokeep labs: https://nokeep.ai
- Base pack NVFP4: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Basalt
- Motor Basalt: https://github.com/jesdga95/basalt
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
