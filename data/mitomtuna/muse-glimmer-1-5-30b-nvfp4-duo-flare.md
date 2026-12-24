# mitomtuna/Muse-Glimmer-1.5-30B-NVFP4-DUO-FLARE

## Resumen

Muse-Glimmer-1.5-30B-NVFP4-DUO-FLARE es un paquete de despliegue preparado para el motor FLARE de NVIDIA, publicado por el usuario mitomtuna, que empaqueta el modelo multimodal meta-models/Muse-Glimmer-1.5-30B-NVFP4 junto con su borrador especulativo DFlash-2. El objetivo es ofrecer una ejecución lista para servir sobre una única GPU NVIDIA Blackwell SM120 (RTX 5090 de 32 GB o RTX PRO 6000 de 96 GB) con cuantización nativa NVFP4 en pesos, KV cache FP8 E4M3 en atención global y hasta 1.048.576 tokens de contexto.

La relevancia de esta variante reside en las optimizaciones de bajo nivel: decodificación especulativa con DFlash-2, verificación dispersa tóp-64, grafos CUDA capturados y un mecanismo de guiado por petición denominado DUO con escala de steering configurable entre 0,0 y 1,0. El paquete ocupa aproximadamente 19 GiB y requiere una asignación fija de GPU de 20,68 GiB. Es importante señalar que se trata de un formato propietario del runtime FLARE y no es cargable por Transformers, vLLM, SGLang ni llama.cpp.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con atención híbrida (13 capas de atención global y 39 capas de ventana deslizante) y borrador especulativo DFlash-2 |
| Parámetros totales | No verificado; el recuento de parámetros del repo no es fiable en paquetes FLARE (el safetensors raíz contiene manifiestos U8, no pesos) |
| Parámetros activos | No disponible |
| Longitud de contexto | 1.048.576 tokens (contexto efectivo anunciado); chunks de prefill de 8.192 tokens |
| Tipos de cuantización | NVFP4 en texto, MXFP8/NVFP4 en visión, W4A16_NVFP4 en el borrador DFlash-2; KV global en FP8 E4M3, KV de ventana deslizante y borrador en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Paquete nativo FLARE (runtime Rust de NVIDIA, sin Python ni compilación en tiempo de ejecución); no compatible con safetensors estándar, GGUF ni formatos habituales |

## Arquitectura y entrenamiento

La arquitectura combina un modelo multimodal de atención híbrida con ventana deslizante de 2.048 tokens (39 de 52 capas) y atención global en 13 capas, lo que permite un contexto declarado de 1.048.576 tokens con un coste KV muy contenido. La visión se implementa mediante procesamiento segmentado en ventanas con 4 ranuras de imagen en paralelo y soporte de prompts multimodales en streaming. Sobre el modelo base se acopla un borrador especulativo DFlash-2 con 15 tokens de draft y verificación de anchura 16, verificación tóp-64 sobre el vocabulario y un cabezal de draft calibrado con output_multiplier=1,0 y sin softcap.

El paquete FLARE incorpora un conjunto de optimizaciones ligeras de kernel: proyecciones QKV+Gate fusionadas en 4 vías sobre las 52 capas, variante NVFP4 TC-GEMV con epílogo de almacenamiento vectorial STG.E.128, normalización RMS normalizada centrada residente en registros con BLOCK_D=8192, fusión de operaciones de muestreo (softcap, SamplingRange con rangos de temperatura 0,0001-2,0, top_p 0,0001-1,0, top_k 1-64, min_p, penalizaciones y semilla) y planes de KV hoistados por capa. El mecanismo DUO de guiado por petición mantiene resultado bit-exacto con steering_scale=0,0 y un sobrecoste inferior al 0,2 % con steering_scale=1,0. No se dispone de información sobre el conjunto de entrenamiento, el número de tokens, la composición del dataset ni el proceso de alineación (RLHF/DPO).

## Capacidades

- Generación de texto y razonamiento multimodal imagen-texto a texto.
- Procesamiento de múltiples imágenes en paralelo (4 ranuras simultáneas) con prompts en streaming.
- Contexto de hasta 1.048.576 tokens, adecuado para documentos y conversaciones muy extensas.
- Decodificación especulativa DFlash-2 integrada para acelerar la generación.
- Muestreo configurable por petición (temperatura, top_p, top_k, min_p, penalizaciones, semilla).
- Guiado de comportamiento por petición mediante el mecanismo DUO con escala de steering en [0,0, 1,0].
- Soporte de hasta 16 peticiones concurrentes con 4.436 kernels y 124 grafos CUDA capturados.
- Capacidad de tool calling y de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multiturno con documentos de referencia muy extensos gracias al contexto de 1.048.576 tokens y al KV global en FP8, que reduce la memoria dedicada al cache en escenarios de diálogo largo.
- Análisis de documentación técnica con imágenes: gracias al pipeline image-text-to-text y a las 4 ranuras de imagen en paralelo, permite ingerir capturas de pantalla, diagramas y tablas escaneadas junto con texto extenso.
- Procesamiento de expedientes largos en una sola GPU: el empaquetado para RTX 5090 de 32 GB y para RTX PRO 6000 de 96 GB facilita desplegar el modelo en estaciones de trabajo on-premise con un único dispositivo.
- Servicio de generación concurrente: el motor FLARE captura 124 grafos CUDA y soporta hasta 16 peticiones concurrentes, lo que favorece despliegues de baja latencia en una GPU.
- Aceleración de respuestas con decodificación especulativa: el borrador DFlash-2 con 15 tokens de draft y verificación tóp-64 resulta útil en servicios donde la latencia de token es crítica y el throughput medido alcanza 183 tok/s con un solo usuario en la configuración de referencia.
- Flujos con comportamiento ajustable por petición: el mecanismo DUO permite modular el comportamiento del modelo por petición con un steering_scale en [0,0, 1,0], útil para experimentación controlada sin reentrenamiento.

## Benchmarks y rendimiento

Medidos por el autor sobre 1× NVIDIA RTX PRO 6000 Blackwell Max-Q (325 W) con límite de memoria de 32 GB, concurrencia máxima 8 y 32,00 GiB de VRAM en uso, con llm-inference-bench v0.9.2, decodificación sostenida de 30 s a temperatura 1,0, top_p 0,95 y top_k 64, más prefill en frío independiente.

Prefill:

| Contexto | Tokens | TTFT | Throughput de prefill | N |
|---|---:|---:|---:|---:|
| 32k | 32.766 | 3,99 s | 8.209 tok/s | 3 |
| 64k | 65.534 | 8,73 s | 7.505 tok/s | 2 |
| 128k | 131.070 | 21,69 s | 6.043 tok/s | 1 |

Decodificación agregada:

| Contexto | C=1 | C=4 | C=8 |
|---|---:|---:|---:|
| 0 tokens de contexto | 183,0 tok/s (186,2 por usuario) | 522,5 tok/s (133,8 por usuario) | 767,5 tok/s |

La cuarta columna de decodificación con C=8 no aparece completa en la información disponible (solo se muestra 10... por truncado del dato), por lo que se indica como no disponible. No se incluyen resultados de benchmarks académicos estándar (MMLU, HumanEval, GSM8K) en la información proporcionada.

## Requisitos de hardware

- Una GPU NVIDIA Blackwell SM120 (RTX 5090 de 32 GB o RTX PRO 6000 Blackwell de 96 GB); el paquete está firmado y preparado para ese perfil.
- Asignación fija de GPU de 20,68 GiB según el autor; el paquete ocupa aproximadamente 19 GiB.
- En la medición de referencia con límite de 32 GB se usaron 32,00 GiB de VRAM y se obtuvo un pool de KV de 1.540.096 tokens (1,54 M).
- Opciones de despliegue: motor FLARE de NVIDIA (Rust, sin Python). Transformers, vLLM, SGLang y llama.cpp no pueden cargar el paquete.
- Firma del paquete: clave local-development incluida en publisher.json; el motor FLARE requiere ejecutar con --publisher-keys publisher.json, --dangerously-approve-key con la huella indicada y --dangerously-accept-publisher local-development.
- Compatibilidad de cuantización exacta: requiere kernels SM120 NVFP4/FP8 disponibles vía FlashInfer y el repositorio comunitario local-inference-lab (b12x).

## Comparativa con modelos similares

| Modelo | Contexto | Cuantización destacada | Licencia | Disponibilidad en runtime habitual |
|---|---:|---|---|---|
| Muse-Glimmer-1.5-30B-NVFP4-DUO-FLARE | 1.048.576 | NVFP4 + KV FP8 E4M3 | Apache-2.0 | Solo FLARE (Rust); incompatible con Transformers, vLLM, SGLang y llama.cpp |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4 (base) | 1.048.576 | NVFP4 | Apache-2.0 | Modelo base empaquetado, no verificado en otros runtimes en la información disponible |
| JMNI-Labs/Muse-Glimmer-1.5-30B-NVFP4-FLARE (relacionado en créditos) | No disponible | NVFP4 con optimizaciones FLARE | No disponible | FLARE |

No se dispone de datos suficientes para comparar con modelos de otras familias ni con variantes de peso alternativas.

## Limitaciones y advertencias

- El paquete solo es cargable por el motor FLARE de NVIDIA; no funciona con Transformers, vLLM, SGLang ni llama.cpp.
- El tamaño de parámetros del repo no es fiable: el badge de Hugging Face lee el manifiesto U8 del safetensors raíz y no los pesos reales.
- La firma usa la clave local-development con aprobación explícita mediante banderas peligrosas (--dangerously-approve-key y --dangerously-accept-publisher), inadecuado para producción sin reemplazo por una clave de confianza.
- No se dispone de información sobre idiomas soportados, sesgos conocidos, alineación ni evaluación de alucinación.
- La variante DUO añade un sobrecoste inferior al 0,2 % a steering_scale=1,0 y mantiene exactitud bit-exacta con steering_scale=0,0, pero su efecto conductual no está documentado en la información proporcionada.
- Los benchmarks publicados corresponden a una configuración custom con límite de VRAM de 32 GB y concurrencia 8; el rendimiento real dependerá del hardware y de la política de memoria.
- La licencia Apache-2.0 procede de los metadatos del paquete y no se ha verificado en la model card del modelo base en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/mitomtuna/Muse-Glimmer-1.5-30B-NVFP4-DUO-FLARE
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Borrador especulativo: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Motor FLARE de NVIDIA: https://github.com/NVIDIA/hyperflare-inference
- FlashInfer: https://github.com/flashinfer-ai/flashinfer
- Kernels SM120 b12x: https://github.com/local-inference-lab
- Recetas FLARE para Muse Glimmer: https://github.com/local-inference-lab/hyperflare-recipes
- Implementación relacionada: https://huggingface.co/JMNI-Labs/Muse-Glimmer-1.5-30B-FLARE
- Arquitectura DUO: https://github.com/jcartu/WARMIND
