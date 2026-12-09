# nahcmon/Qwen4-35B-A3B-fast-GGUF

## Resumen

Qwen4-35B-A3B-fast-GGUF es una cuantización GPTQ en formato GGUF del modelo Qwen4-35B-A3B del equipo Qwen, publicada por el usuario nahcmon. Se trata de una variante orientada a inferencia local eficiente sobre llama.cpp, con un enfoque explícito en mantener la calidad de cuantización por debajo de la referencia UD-Q4_K_XL de Unsloth mientras se habilita la ejecución en una GPU de 12 GB mediante offload parcial de expertos a RAM del sistema. El repositorio incluye además un drafter especulativo DFlash2 convertido a GGUF para el modo de máxima velocidad.

El modelo base es un MoE con arquitectura híbrida (atención dispersa con indexador, GDN y mezcladores de hiperconexión, según la model card), aunque los parámetros totales declarados en safetensors (395.158.784, unos 395 M) no coinciden con el nombre comercial "35B-A3B", lo que sugiere que el dato de safetensors corresponde a un componente o está mal reportado. La model card describe decodificación especulativa, caché KV de 4/8 bits, soporte de visión mediante `mmproj-F16.gguf` y ventanas de contexto de hasta 128k tokens en el modo Quality.

La relevancia actual reside en que demuestra que un MoE grande puede servirse en hardware de consumo con pérdida de calidad medible y documentada (KLD 0.0647 frente a Q8_0), usando técnicas de cuantización por bloques con compensación de error y covarianza real de entrada por experto. Es una ficha útil para desarrolladores que quieran evaluar el trade-off velocidad/calidad/VRAM antes de desplegar Qwen4 en local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con atención dispersa (indexador sparse-attention), GDN e hiperconexiones; transformer híbrido según model card |
| Parametros totales | 35B nominales (nombre del modelo); 395.158.784 reportados en safetensors (dato inconsistente) |
| Parametros activos | A3B (~3B activos, según nomenclatura) |
| Longitud de contexto | 128k en modo Quality; 96k en modo Fast; 64k en Fast + DFlash2 |
| Tipos de cuantizacion | GPTQ por experto con tipos Q4_K / Q5_K / Q6_K; tensores no-expertos en Q8_0; tabla de tokens por capa en Q8_0; drafter en Q5_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); repo de 25,4 GB en dos ficheros principales |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE con enrutamiento top-8 y atención dispersa mediante indexador, además de componentes GDN (probablemente gated delta network o similar) y mezcladores de hiperconexión. La model card menciona que el enrutamiento top-8 y el indexador de atención dispersa "flipean" bajo perturbaciones pequeñas, lo que explica el suelo de KLD incluso en Q8_0 (0.0533 frente a PyTorch de precisión completa). No se detallan datos de entrenamiento (número de tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

La innovación de esta publicación está en el proceso de cuantización: los expertos se cuantizan con GPTQ bloque a bloque (256 columnas) con compensación de error, usando la covarianza real de entrada de cada experto registrada con `llama-imatrix`. El resultado es una reducción de ~20 % en el error de salida por experto respecto a UD-Q4_K_XL. Todos los tensores no-expertos (atención, GDN, mezcladores, router, experto compartido, embeddings, salida) se mantienen en Q8_0. Adicionalmente, el motor modificado incluye kernels fusionados de hiperconexión, un kernel mat-vec para filas cortas de expertos MoE (+8-12 % en decode), caché de grafos CUDA por token completo, buffer redimensionado del indexador de atención dispersa y alimentación del drafter DFlash2 desde el mix de hiperconexión de Qwen4.

## Capacidades

- Generación de texto y razonamiento multi-turno con contexto de hasta 128k tokens en modo Quality.
- Entrada de imágenes: requiere `mmproj-F16.gguf` de Unsloth; una foto de 4032x3024 tarda ~1 s en procesarse.
- Decodificación especulativa mediante drafter DFlash2 (modo Fast + DFlash2) para acelerar la generación.
- Soporte de plantillas Jinja (`--jinja`) y servidor compatible con endpoints (`endpoints_compatible` en tags).
- Ejecución multi-chat: el launcher por defecto reparte el contexto entre 4 chats.
- Cuantización de caché KV configurable (4 bits en modos Fast, 8 bits en Quality).
- No se documenta soporte explícito de tool calling, function calling ni agentes multi-paso en la información disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente local con visión en GPU de 12 GB: el modo Quality permite cargar el modelo con encoder de imagen y 128k de contexto en una RTX 3080 Ti, sirviendo para análisis de capturas, documentos escaneados o fotos con preguntas en lenguaje natural.
- Procesamiento de documentos largos: con 128k tokens de contexto y prefill de 1.554 tok/s en caliente, es adecuado para resumir contratos, informes o expedientes que no caben en modelos de contexto corto.
- Despliegue en estaciones de trabajo sin GPU de datacenter: el offload de expertos a RAM con caché GPU de 3,75 GB permite servir el modelo en equipos con 32 GB de RAM y NVMe, sin necesidad de A100/H100.
- Chat multi-sesión en local: el launcher reparte el contexto entre 4 chats, útil para un pequeño equipo o para un asistente personal que mantiene varias conversaciones abiertas.
- Prototipado rápido de aplicaciones sobre llama.cpp: al ser GGUF con servidor compatible con endpoints, se integra en pipelines existentes de llama-server sin reescribir la capa de inferencia.
- Evaluación comparativa de cuantizaciones: el repo documenta KLD, top-1 y PPL frente a Q8_0 y UD-Q4_K_XL, lo que lo convierte en referencia para medir el impacto de distintas estrategias de cuantización en MoE.
- Inferencia de baja latencia en modo Fast: 142-157 tok/s de decode en 12 GB de VRAM sirve para aplicaciones interactivas donde la calidad Q4 es suficiente.

## Benchmarks y rendimiento

Calidad (kld.py, 80 x 512 tokens, frente a Unsloth Q8_0):

| Fichero | KLD medio | KLD 99 % | Top-1 | PPL |
|---|---:|---:|---:|---:|
| Unsloth UD-Q4_K_XL | 0.0812 | 1.179 | 92.72 % | 2.700 |
| Unsloth UD-Q4_K_XL + tabla Q8 | 0.0691 | 1.010 | 93.34 % | 2.688 |
| Esta cuantización | 0.0647 | 0.951 | 93.28 % | 2.688 |
| Esta cuantización, KV 8 bits | 0.0669 | 1.006 | 93.29 % | 2.697 |
| Esta cuantización, KV 4 bits | 0.0750 | 1.103 | 92.90 % | 2.698 |

Frente a PyTorch de precisión completa con pesos Q8: esta cuantización 0.0754, UD-Q4_K_XL + tabla Q8 0.0782, Q8_0 de llama.cpp 0.0533 (suelo).

Velocidad (RTX 3080 Ti 12 GB, Ryzen 5 5600X, 32 GB RAM, NVMe):

| Modo | Modelo | Decode | Prefill 28.8k | Contexto | KLD / top-1 |
|---|---|---:|---:|---:|---:|
| Fast + DFlash2 | Unsloth UD-IQ1_M + drafter, todo en VRAM | 157 tok/s | 2.296 tok/s | 64k | 0.416 / 82.5 % |
| Fast | Unsloth UD-IQ1_M, todo en VRAM | 142 tok/s | 2.361 tok/s | 96k | 0.416 / 82.5 % |
| Quality | Esta cuantización, expertos en RAM + 3,75 GB caché GPU | 50 tok/s | 1.554 tok/s | 128k | 0.067 / 93.3 % |

Comparativa de velocidad en modo Quality frente a llama.cpp estándar con UD-Q4_K_XL: decode corto 50,2 vs 29,1 tok/s; prefill 28.8k 1.554 vs 76 tok/s; decode tras prompt de 28.8k 54,5 vs 21,3 tok/s. Prompt más largo probado: 123k tokens a 1.582 tok/s sin spill a memoria compartida. El primer prompt largo tras arrancar es más lento (~380-650 tok/s) mientras se leen expertos de disco.

## Requisitos de hardware

- VRAM: 12 GB para el modo Quality (3,75 GB de caché de expertos + resto de tensores y caché KV); el modo Fast cabe íntegramente en VRAM de 12 GB con UD-IQ1_M.
- RAM del sistema: 32 GB recomendados; los expertos y la tabla de tokens Q8_0 residen en RAM (la tabla no consume VRAM).
- Almacenamiento: NVMe recomendado; el primer prompt largo lee expertos de disco a ~380-650 tok/s.
- GPU probada: RTX 3080 Ti 12 GB. No se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo de 12 GB o superior; no se especifica comportamiento en GPUs de 8 GB o menos.
- Despliegue: llama.cpp con la rama modificada `nahcmon/qwen4-fast-llama.cpp` (necesaria para `--moe-cache-*`, `MTMD_WEIGHTS_ON_HOST=2`, fix del buffer del indexador y reparto CPU de batch pequeño). llama.cpp estándar requiere contexto menor.
- Throughput: 50 tok/s decode en Quality, 142-157 tok/s en Fast; prefill 1.554-2.361 tok/s según modo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad (KLD vs Q8) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta cuantización (Quality) | 35B MoE / ~3B activos | 128k | 0.0647 | Apache-2.0 | GGUF, repo propio |
| Unsloth UD-Q4_K_XL | 35B MoE / ~3B activos | 36k según prueba | 0.0812 | Apache-2.0 | GGUF en Unsloth |
| Unsloth UD-IQ1_M | 35B MoE / ~3B activos | 96k | 0.416 | Apache-2.0 | GGUF en Unsloth |
| Q8_0 llama.cpp | 35B MoE / ~3B activos | según VRAM | 0.0533 (suelo) | Apache-2.0 | GGUF en Unsloth |

No se dispone de comparación con modelos de otros proveedores (Llama, Mistral, DeepSeek) en la información proporcionada.

## Limitaciones y advertencias

- El dato de parámetros totales en safetensors (395.158.784) no concuerda con el nombre "35B-A3B"; verificar antes de dimensionar despliegues.
- El modelo base presenta sensibilidad al ruido: el enrutamiento top-8 y el indexador de atención dispersa cambian bajo perturbaciones mínimas, lo que fija un suelo de KLD incluso en Q8_0.
- La cuantización a 4 bits de la caché KV degrada más a esta cuantización que al modelo Fast (KLD 0.0750 vs 0.0647); el launcher usa 8 bits por defecto en Quality.
- Requiere una rama modificada de llama.cpp; llama.cpp estándar necesita reducir el contexto.
- El primer prompt largo tras arrancar es notablemente más lento por lectura de expertos desde disco.
- No se documentan sesgos, capacidades multilingües ni comportamiento de tool calling; no asumir estas capacidades sin evaluarlas.
- Riesgo de alucinación no cuantificado en la información disponible.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar los términos del modelo base Qwen4-35B-A3B y de los componentes de terceros (Unsloth, RadixArk) por separado.
- El repositorio tiene 0 likes y 474 descargas; es una publicación de un autor individual, no oficial de Qwen ni de Unsloth.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nahcmon/Qwen4-35B-A3B-fast-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor y launcher: https://github.com/nahcmon/qwen4-fast-llama.cpp
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- GGUF de Unsloth (tabla Q8_0 y mmproj): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
